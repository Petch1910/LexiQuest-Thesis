import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:vocab_learning_app/core/theme/app_theme.dart';
import 'package:vocab_learning_app/core/widgets/shared_widgets.dart';
import 'package:vocab_learning_app/data/firestore_service.dart';
import 'package:vocab_learning_app/data/models.dart';
import 'package:vocab_learning_app/data/sync_controller.dart';
import 'package:vocab_learning_app/features/motivation/theme_preview_screen.dart';

/// Screen 21: Reward Shop (5 Filters incl. เกียรติยศ, Dual-Currency, Online-Only Atomic Tx)
class RewardShopScreen extends StatefulWidget {
  const RewardShopScreen({
    super.key,
    required this.uid,
    required this.profile,
  });

  final String uid;
  final UserProfile profile;

  @override
  State<RewardShopScreen> createState() => _RewardShopScreenState();
}

class _RewardShopScreenState extends State<RewardShopScreen> {
  ShopCategory? _filter; // null = All (ทั้งหมด)
  String? _busyItemId;
  late Stream<Set<String>> _invStream;
  late Stream<UserProfile?> _profileStream;

  @override
  void initState() {
    super.initState();
    final fs = context.read<FirestoreService>();
    _invStream = fs.watchInventoryIds(widget.uid);
    _profileStream = fs.watchProfile(widget.uid);
  }

  Future<void> _buy(ShopItem item, bool isOnline) async {
    setState(() => _busyItemId = item.id);
    try {
      await context.read<FirestoreService>().purchaseShopItemAtomic(
            widget.uid,
            item,
            isOnline: isOnline,
          );
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(content: Text('แลก "${item.nameTh}" สำเร็จ!')),
        );
      }
    } catch (e) {
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(
            content: Text(e.toString().replaceFirst('Bad state: ', '')),
          ),
        );
      }
    } finally {
      if (mounted) setState(() => _busyItemId = null);
    }
  }

  Future<void> _equip(ShopItem item) async {
    final fs = context.read<FirestoreService>();
    if (item.category == ShopCategory.theme) {
      await context.read<ThemeController>().setTheme(item.assetKey);
      await fs.updateProfileFields(widget.uid, {'activeThemeId': item.assetKey});
    } else if (item.category == ShopCategory.outfit) {
      await fs.updateProfileFields(
        widget.uid,
        {'equippedLexiOutfit': item.assetKey},
      );
    }
    if (mounted) {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text('ใช้งาน "${item.nameTh}" แล้ว')),
      );
    }
  }

  @override
  Widget build(BuildContext context) {
    final c = context.lexi;
    final isOnline = context.watch<SyncController>().isOnline;
    final activeTheme = context.watch<ThemeController>().activeThemeId;

    final filteredItems = _filter == null
        ? kShopCatalog
        : kShopCatalog.where((i) => i.category == _filter).toList();

    return StreamBuilder<UserProfile?>(
      stream: _profileStream,
      initialData: widget.profile,
      builder: (_, profSnap) {
        final liveProfile = profSnap.data ?? widget.profile;
        return Scaffold(
          appBar: AppBar(
            title: const Text('ร้านค้ารางวัล'),
            actions: [
              TextButton.icon(
                onPressed: () => Navigator.of(context).push(
                  MaterialPageRoute(
                    builder: (_) => ThemePreviewScreen(
                      uid: widget.uid,
                      profile: liveProfile,
                    ),
                  ),
                ),
                icon: const Icon(Icons.palette_outlined, size: 18),
                label: const Text('ดูตัวอย่างธีม'),
              ),
            ],
          ),
          body: StreamBuilder<Set<String>>(
            stream: _invStream,
        builder: (_, invSnap) {
          final owned = invSnap.data ?? const <String>{};
          return ListView(
            padding: const EdgeInsets.all(16),
            children: [
              // Dual-Currency Banner (Spendable vs Immutable Research Cumulative Score)
              AppCard(
                child: Row(
                  children: [
                    Expanded(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Text(
                            'คะแนนสำหรับแลกรางวัล',
                            style: TextStyle(color: c.mutedInk, fontSize: 11),
                          ),
                          Text(
                            '${liveProfile.spendablePoints} แต้ม',
                            style: TextStyle(
                              fontSize: 20,
                              fontWeight: FontWeight.w800,
                              color: c.primary,
                            ),
                          ),
                        ],
                      ),
                    ),
                    Container(width: 1, height: 34, color: c.border),
                    const SizedBox(width: 12),
                    Expanded(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Text(
                            'คะแนนสะสมทั้งหมด (ไม่ถูกหัก)',
                            style: TextStyle(color: c.mutedInk, fontSize: 11),
                          ),
                          Text(
                            '${liveProfile.cumulativeScore} คะแนน',
                            style: TextStyle(
                              fontSize: 18,
                              fontWeight: FontWeight.w800,
                              color: c.correct,
                            ),
                          ),
                        ],
                      ),
                    ),
                  ],
                ),
              ),
              if (!isOnline) ...[
                const SizedBox(height: 10),
                AppCard(
                  color: c.warningBg,
                  padding: const EdgeInsets.all(12),
                  child: Text(
                    'กรุณาเชื่อมต่ออินเทอร์เน็ตเพื่อแลกรางวัล เพื่อความถูกต้องของยอดคะแนน',
                    style: TextStyle(
                      color: c.warning,
                      fontWeight: FontWeight.w700,
                      fontSize: 12,
                    ),
                  ),
                ),
              ],
              const SizedBox(height: 12),
              // All 5 filters including เกียรติยศ
              SingleChildScrollView(
                scrollDirection: Axis.horizontal,
                child: Row(
                  children: [
                    ChoiceChip(
                      label: const Text('ทั้งหมด'),
                      selected: _filter == null,
                      onSelected: (_) => setState(() => _filter = null),
                    ),
                    const SizedBox(width: 6),
                    ChoiceChip(
                      label: const Text('ธีม'),
                      selected: _filter == ShopCategory.theme,
                      onSelected: (_) =>
                          setState(() => _filter = ShopCategory.theme),
                    ),
                    const SizedBox(width: 6),
                    ChoiceChip(
                      label: const Text('ชุด Lexi'),
                      selected: _filter == ShopCategory.outfit,
                      onSelected: (_) =>
                          setState(() => _filter = ShopCategory.outfit),
                    ),
                    const SizedBox(width: 6),
                    ChoiceChip(
                      label: const Text('ตัวช่วย'),
                      selected: _filter == ShopCategory.booster,
                      onSelected: (_) =>
                          setState(() => _filter = ShopCategory.booster),
                    ),
                    const SizedBox(width: 6),
                    ChoiceChip(
                      avatar: Icon(
                        Icons.star_rounded,
                        size: 16,
                        color: _filter == ShopCategory.honor
                            ? c.onPrimary
                            : c.warning,
                      ),
                      label: const Text('เกียรติยศ'),
                      selected: _filter == ShopCategory.honor,
                      onSelected: (_) =>
                          setState(() => _filter = ShopCategory.honor),
                    ),
                  ],
                ),
              ),
              const SizedBox(height: 12),
              ...filteredItems.map((item) {
                final isBooster = item.category == ShopCategory.booster;
                final isOwned = owned.contains(item.id) && !isBooster;
                final boosterStock = item.assetKey == 'streak_shield'
                    ? liveProfile.streakShieldCount
                    : (item.assetKey == 'hint_pack'
                        ? liveProfile.hintCount
                        : 0);
                final isEquipped =
                    (item.category == ShopCategory.theme &&
                        activeTheme == item.assetKey) ||
                    (item.category == ShopCategory.outfit &&
                        liveProfile.equippedLexiOutfit == item.assetKey);
                final canAfford = liveProfile.spendablePoints >= item.cost;

                if (item.category == ShopCategory.theme) {
                  final palette = AppTheme.palette(item.assetKey);
                  final moodText = palette.brightness == Brightness.dark
                      ? 'โทนมืด'
                      : 'โทนสว่าง';

                  return Padding(
                    padding: const EdgeInsets.only(bottom: 12),
                    child: AppCard(
                      padding: const EdgeInsets.all(12),
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.stretch,
                        children: [
                          GestureDetector(
                            onTap: () => Navigator.of(context).push(
                              MaterialPageRoute(
                                builder: (_) => ThemePreviewScreen(
                                  uid: widget.uid,
                                  profile: liveProfile,
                                  initialThemeId: item.assetKey,
                                ),
                              ),
                            ),
                            child: ThemePosterPreview(palette: palette),
                          ),
                          const SizedBox(height: 10),
                          Row(
                            children: [
                              Expanded(
                                child: Text(
                                  item.nameTh,
                                  maxLines: 1,
                                  overflow: TextOverflow.ellipsis,
                                  style: const TextStyle(
                                    fontWeight: FontWeight.w800,
                                    fontSize: 15,
                                  ),
                                ),
                              ),
                              const SizedBox(width: 6),
                              Container(
                                padding: const EdgeInsets.symmetric(
                                  horizontal: 8,
                                  vertical: 2,
                                ),
                                decoration: BoxDecoration(
                                  color: c.canvas,
                                  borderRadius: BorderRadius.circular(999),
                                  border: Border.all(color: c.border),
                                ),
                                child: Text(
                                  moodText,
                                  style: TextStyle(
                                    color: c.mutedInk,
                                    fontSize: 10,
                                    fontWeight: FontWeight.w700,
                                  ),
                                ),
                              ),
                              if (isEquipped) ...[
                                const SizedBox(width: 6),
                                Container(
                                  padding: const EdgeInsets.symmetric(
                                    horizontal: 8,
                                    vertical: 2,
                                  ),
                                  decoration: BoxDecoration(
                                    color: c.correctBg,
                                    borderRadius: BorderRadius.circular(999),
                                  ),
                                  child: Text(
                                    'ใช้งานอยู่',
                                    style: TextStyle(
                                      color: c.correct,
                                      fontSize: 10,
                                      fontWeight: FontWeight.w800,
                                    ),
                                  ),
                                ),
                              ],
                            ],
                          ),
                          const SizedBox(height: 4),
                          Text(
                            item.descriptionTh,
                            style: TextStyle(
                              color: c.mutedInk,
                              fontSize: 12,
                            ),
                          ),
                          const SizedBox(height: 10),
                          Row(
                            children: [
                              Expanded(
                                child: OutlinedButton.icon(
                                  onPressed: () => Navigator.of(context).push(
                                    MaterialPageRoute(
                                      builder: (_) => ThemePreviewScreen(
                                        uid: widget.uid,
                                        profile: liveProfile,
                                        initialThemeId: item.assetKey,
                                      ),
                                    ),
                                  ),
                                  icon: const Icon(
                                    Icons.visibility_outlined,
                                    size: 16,
                                  ),
                                  label: const Text(
                                    'ทดลองดูเต็มจอ',
                                    maxLines: 1,
                                    overflow: TextOverflow.ellipsis,
                                  ),
                                ),
                              ),
                              const SizedBox(width: 8),
                              Expanded(
                                child: isOwned
                                    ? FilledButton.tonal(
                                        onPressed: isEquipped
                                            ? null
                                            : () => _equip(item),
                                        child: Text(
                                          isEquipped
                                              ? 'ใช้งานอยู่'
                                              : 'ใช้งานธีมนี้',
                                          maxLines: 1,
                                          overflow: TextOverflow.ellipsis,
                                        ),
                                      )
                                    : FilledButton(
                                        onPressed: (isOnline &&
                                                canAfford &&
                                                _busyItemId == null)
                                            ? () => _buy(item, isOnline)
                                            : null,
                                        child: Text(
                                          'แลก ${item.cost} แต้ม',
                                          maxLines: 1,
                                          overflow: TextOverflow.ellipsis,
                                        ),
                                      ),
                              ),
                            ],
                          ),
                        ],
                      ),
                    ),
                  );
                }

                return Padding(
                  padding: const EdgeInsets.only(bottom: 10),
                  child: AppCard(
                    child: Row(
                      children: [
                        if (item.category == ShopCategory.outfit)
                          LexiMascot(outfit: item.assetKey, size: 46)
                        else
                          CircleAvatar(
                            backgroundColor: c.primary.withValues(alpha: 0.14),
                            foregroundColor: c.primary,
                            child: Icon(switch (item.category) {
                              ShopCategory.theme => Icons.palette_rounded,
                              ShopCategory.outfit => Icons.checkroom_rounded,
                              ShopCategory.booster => Icons.bolt_rounded,
                              ShopCategory.honor => Icons.star_rounded,
                            }),
                          ),
                        const SizedBox(width: 12),
                        Expanded(
                          child: Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              Text(
                                isBooster && boosterStock > 0
                                    ? '${item.nameTh} (มี $boosterStock)'
                                    : item.nameTh,
                                style: const TextStyle(
                                  fontWeight: FontWeight.w800,
                                  fontSize: 14,
                                ),
                              ),
                              Text(
                                item.descriptionTh,
                                style: TextStyle(
                                  color: c.mutedInk,
                                  fontSize: 12,
                                ),
                              ),
                            ],
                          ),
                        ),
                        const SizedBox(width: 8),
                        if (isOwned)
                          OutlinedButton(
                            onPressed: isEquipped ||
                                    (item.category != ShopCategory.theme &&
                                        item.category != ShopCategory.outfit)
                                ? null
                                : () => _equip(item),
                            child: Text(
                              isEquipped
                                  ? 'ใช้งานอยู่'
                                  : (item.category == ShopCategory.theme ||
                                          item.category == ShopCategory.outfit)
                                      ? 'สวมใส่'
                                      : 'มีแล้ว ✓',
                            ),
                          )
                        else
                          FilledButton(
                            onPressed: (isOnline &&
                                    canAfford &&
                                    _busyItemId == null)
                                ? () => _buy(item, isOnline)
                                : null,
                            child: Text('${item.cost} แต้ม'),
                          ),
                      ],
                    ),
                  ),
                );
              }),
            ],
          );
        },
      ),
    );
      },
    );
  }
}
